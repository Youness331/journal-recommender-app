FROM public.ecr.aws/lambda/python:3.10

# Install system dependencies
RUN yum install -y gcc gcc-c++ make

# Copy requirements
COPY requirements.txt ${LAMBDA_TASK_ROOT}

RUN pip install --no-cache-dir -r ${LAMBDA_TASK_ROOT}/requirements.txt

# NLTK data
RUN python -m nltk.downloader -d ${LAMBDA_TASK_ROOT}/nltk_data punkt stopwords wordnet
ENV NLTK_DATA=${LAMBDA_TASK_ROOT}/nltk_data

# Copy project files
COPY data ${LAMBDA_TASK_ROOT}/data
COPY modeling ${LAMBDA_TASK_ROOT}/modeling
COPY templates ${LAMBDA_TASK_ROOT}/templates
COPY static ${LAMBDA_TASK_ROOT}/static
COPY app.py ${LAMBDA_TASK_ROOT}

# Generate models at build time
RUN python ${LAMBDA_TASK_ROOT}/modeling/generate_model_files.py

# Lambda handler
CMD ["app.lambda_handler"]
