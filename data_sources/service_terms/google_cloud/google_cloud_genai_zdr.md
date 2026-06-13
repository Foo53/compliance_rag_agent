# Gemini Enterprise Agent Platform and Zero Data Retention

Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/resources/zero-data-retention

Gemini Enterprise Agent Platform and zero data retention | Google Cloud Documentation Skip to main content

Technology areas close

AI and ML

Application development

Application hosting

Compute

Data analytics and pipelines

Databases

Distributed, hybrid, and multicloud

Industry solutions

Migration

Networking

Observability and monitoring

Security

Storage

Cross-product tools close

Access and resources management

Costs and usage management

Infrastructure as code

SDK, languages, frameworks, and tools

/ Console

English

Deutsch

Español – América Latina

Français

Indonesia

Italiano

Português – Brasil

中文 – 简体

中文 – 繁體

日本語

한국어

Sign in

Gemini Enterprise Agent Platform

Start free Overview Studio Agents Models Notebooks Pricing

Agent Platform

Generative AI

Engineering Blog

Technology areas

More

Overview

Studio

Agents

Models

Notebooks

Pricing

More

Engineering Blog

Cross-product tools

More

Console

Home

Platform overview

Agent Platform documentation

Studio

Agents

Models

Notebooks

API reference

All APIs and reference

Client libraries

Install the client libraries

C# reference

Go reference

Java reference

Node.js reference

Agent Platform in express mode

Express mode REST API reference

v1

Overview

countTokens

generateContent

streamGenerateContent

v1beta1

Overview

countTokens

generateContent

streamGenerateContent

REST API reference

All methods

v1

REST Resources

media

Overview

upload

operations

Overview

cancel

delete

get

list

wait

projects.locations

Overview

askContexts

asyncRetrieveContexts

augmentPrompt

corroborateContent

deploy

evaluateInstances

generateSyntheticData

getRagEngineConfig

retrieveContexts

updateRagEngineConfig

projects.locations.batchPredictionJobs

Overview

cancel

create

delete

get

list

projects.locations.cachedContents

Overview

create

delete

get

list

patch

projects.locations.customJobs

Overview

cancel

create

delete

get

list

projects.locations.datasets

Overview

create

delete

export

get

import

list

patch

searchDataItems

projects.locations.datasets.annotationSpecs

Overview

get

projects.locations.datasets.dataItems

Overview

list

projects.locations.datasets.dataItems.annotations

Overview

list

projects.locations.datasets.datasetVersions

Overview

create

delete

get

list

patch

restore

projects.locations.datasets.savedQueries

Overview

delete

list

projects.locations.deploymentResourcePools

Overview

create

delete

get

list

patch

queryDeployedModels

projects.locations.endpoints

Overview

computeTokens

countTokens

create

delete

deployModel

directPredict

directRawPredict

explain

generateContent

get

list

mutateDeployedModel

patch

predict

rawPredict

serverStreamingPredict

streamGenerateContent

streamRawPredict

undeployModel

update

projects.locations.featureGroups

Overview

create

delete

get

getIamPolicy

list

patch

setIamPolicy

testIamPermissions

projects.locations.featureGroups.features

Overview

batchCreate

create

delete

get

list

patch

projects.locations.featureOnlineStores

Overview

create

delete

get

getIamPolicy

list

patch

setIamPolicy

testIamPermissions

projects.locations.featureOnlineStores.featureViews

Overview

create

delete

directWrite

fetchFeatureValues

generateFetchAccessToken

get

getIamPolicy

list

patch

searchNearestEntities

setIamPolicy

sync

testIamPermissions

projects.locations.featureOnlineStores.featureViews.featureViewSyncs

Overview

get

list

projects.locations.featurestores

Overview

batchReadFeatureValues

create

delete

get

getIamPolicy

list

patch

searchFeatures

setIamPolicy

testIamPermissions

projects.locations.featurestores.entityTypes

Overview

create

delete

deleteFeatureValues

exportFeatureValues

get

getIamPolicy

importFeatureValues

list

patch

readFeatureValues

setIamPolicy

streamingReadFeatureValues

testIamPermissions

writeFeatureValues

projects.locations.featurestores.entityTypes.features

Overview

batchCreate

create

delete

get

list

patch

projects.locations.hyperparameterTuningJobs

Overview

cancel

create

delete

get

list

projects.locations.indexEndpoints

Overview

create

delete

deployIndex

get

list

mutateDeployedIndex

patch

undeployIndex

projects.locations.indexes

Overview

create

delete

get

list

patch

removeDatapoints

upsertDatapoints

projects.locations.metadataStores

Overview

create

delete

get

list

projects.locations.metadataStores.artifacts

Overview

create

delete

get

list

patch

purge

queryArtifactLineageSubgraph

projects.locations.metadataStores.contexts

Overview

addContextArtifactsAndExecutions

addContextChildren

create

delete

get

list

patch

purge

queryContextLineageSubgraph

removeContextChildren

projects.locations.metadataStores.executions

Overview

addExecutionEvents

create

delete

get

list

patch

purge

queryExecutionInputsAndOutputs

projects.locations.metadataStores.metadataSchemas

Overview

create

get

list

projects.locations.migratableResources

Overview

batchMigrate

search

projects.locations.modelDeploymentMonitoringJobs

Overview

create

delete

get

list

patch

pause

resume

searchModelDeploymentMonitoringStatsAnomalies

projects.locations.models

Overview

copy

delete

deleteVersion

export

get

getIamPolicy

list

listCheckpoints

listVersions

mergeVersionAliases

patch

setIamPolicy

testIamPermissions

updateExplanationDataset

upload

projects.locations.models.evaluations

Overview

get

import

list

projects.locations.models.evaluations.slices

Overview

batchImport

get

list

projects.locations.nasJobs

Overview

cancel

create

delete

get

list

projects.locations.nasJobs.nasTrialDetails

Overview

get

list

projects.locations.notebookExecutionJobs

Overview

create

delete

get

list

projects.locations.notebookRuntimeTemplates

Overview

create

delete

get

getIamPolicy

list

patch

setIamPolicy

testIamPermissions

projects.locations.notebookRuntimes

Overview

assign

delete

get

list

start

stop

upgrade

projects.locations.operations

Overview

cancel

delete

get

list

wait

projects.locations.persistentResources

Overview

create

delete

get

list

patch

reboot

projects.locations.pipelineJobs

Overview

batchCancel

batchDelete

cancel

create

delete

get

list

projects.locations.publishers.models

Overview

computeTokens

countTokens

embedContent

generateContent

predict

rawPredict

serverStreamingPredict

streamGenerateContent

streamRawPredict

projects.locations.ragCorpora

Overview

create

delete

get

list

patch

projects.locations.ragCorpora.ragFiles

Overview

delete

get

import

list

projects.locations.reasoningEngines

Overview

asyncQuery

cancelAsyncQuery

create

delete

get

list

patch

query

streamQuery

projects.locations.reasoningEngines.runtimeRevisions

Overview

query

streamQuery

projects.locations.reasoningEngines.sessions

Overview

appendEvent

create

delete

get

list

patch

projects.locations.reasoningEngines.sessions.events

Overview

list

projects.locations.schedules

Overview

create

delete

get

list

patch

pause

resume

projects.locations.specialistPools

Overview

create

delete

get

list

patch

projects.locations.studies

Overview

create

delete

get

list

lookup

projects.locations.studies.trials

Overview

addTrialMeasurement

checkTrialEarlyStoppingState

complete

create

delete

get

list

listOptimalTrials

stop

suggest

projects.locations.tensorboards

Overview

batchRead

create

delete

get

list

patch

readSize

readUsage

projects.locations.tensorboards.experiments

Overview

batchCreate

create

delete

get

list

patch

write

projects.locations.tensorboards.experiments.runs

Overview

batchCreate

create

delete

get

list

patch

write

projects.locations.tensorboards.experiments.runs.timeSeries

Overview

create

delete

exportTensorboardTimeSeries

get

list

patch

read

readBlobData

projects.locations.trainingPipelines

Overview

cancel

create

delete

get

list

projects.locations.tuningJobs

Overview

cancel

create

get

list

rebaseTunedModel

publishers.models

Overview

get

reasoningEngines.v1.projects.locations.reasoningEngines.api

Overview

invokeReasoningEngine

reasoningEngines.v1.projects.locations.reasoningEngines.runtimeRevisions.api

Overview

invokeReasoningEngine

reasoningEngines.v1beta1.projects.locations.reasoningEngines.api

Overview

invokeReasoningEngine

reasoningEngines.v1beta1.projects.locations.reasoningEngines.runtimeRevisions.api

Overview

invokeReasoningEngine

reasoningEngines.ws.v1.projects.locations.reasoningEngines.api

Overview

bidiInvokeReasoningEngine

reasoningEngines.ws.v1.projects.locations.reasoningEngines.revisions.runtimeRevisions.api

Overview

bidiInvokeReasoningEngine

reasoningEngines.ws.v1beta1.projects.locations.reasoningEngines.api

Overview

bidiInvokeReasoningEngine

reasoningEngines.ws.v1beta1.projects.locations.reasoningEngines.revisions.runtimeRevisions.api

Overview

bidiInvokeReasoningEngine

Types

Annotation

ApiKeyConfig

AssignNotebookRuntimeOperationMetadata

AutomaticResources

BatchCreateFeaturesOperationMetadata

BatchCreateFeaturesResponse

BatchMigrateResourcesOperationMetadata

BatchMigrateResourcesResponse

BatchReadFeatureValuesOperationMetadata

BatchReadFeatureValuesResponse

BigQueryDestination

BigQuerySource

CheckTrialEarlyStoppingStateMetatdata

CheckTrialEarlyStoppingStateResponse

ComputeTokensResponse

Content

CopyModelOperationMetadata

CopyModelResponse

CountTokensResponse

CreateDatasetOperationMetadata

CreateDatasetVersionOperationMetadata

CreateDeploymentResourcePoolOperationMetadata

CreateEndpointOperationMetadata

CreateEntityTypeOperationMetadata

CreateFeatureGroupOperationMetadata

CreateFeatureOnlineStoreOperationMetadata

CreateFeatureOperationMetadata

CreateFeatureViewOperationMetadata

CreateFeaturestoreOperationMetadata

CreateIndexEndpointOperationMetadata

CreateIndexOperationMetadata

CreateMetadataStoreOperationMetadata

CreateNotebookExecutionJobOperationMetadata

CreateNotebookRuntimeTemplateOperationMetadata

CreatePersistentResourceOperationMetadata

CreateRegistryFeatureOperationMetadata

CreateSpecialistPoolOperationMetadata

CreateTensorboardOperationMetadata

CsvSource

DataItem

DedicatedResources

DeleteFeatureValuesOperationMetadata

DeleteFeatureValuesResponse

DeleteMetadataStoreOperationMetadata

DeleteOperationMetadata

DeployIndexOperationMetadata

DeployIndexResponse

DeployModelOperationMetadata

DeployModelResponse

DeployOperationMetadata

DeployResponse

DeploymentStage

DestinationFeatureSetting

EncryptionSpec

Event

Explanation

ExplanationSpec

ExportDataOperationMetadata

ExportDataResponse

ExportFeatureValuesOperationMetadata

ExportFeatureValuesResponse

ExportModelOperationMetadata

ExportModelResponse

Fact

FeatureSelector

FeatureValue

FeatureValueDestination

FeatureViewDataKey

FetchFeatureValuesResponse

GcsSource

GenerateContentResponse

GenerateVideoResponse

GenericOperationMetadata

GroundingMetadata

HarmBlockThreshold

HarmCategory

ImportDataOperationMetadata

ImportDataResponse

ImportFeatureValuesOperationMetadata

ImportFeatureValuesResponse

JobState

LineageSubgraph

ListFeaturesResponse

Measurement

ModalityTokenCount

ModelArmorConfig

ModelContainerSpec

ModelExplanation

MutateDeployedIndexOperationMetadata

MutateDeployedIndexResponse

MutateDeployedModelOperationMetadata

MutateDeployedModelResponse

NasTrial

NearestNeighborSearchOperationMetadata

NetworkSpec

NotebookEucConfig

NotebookExecutionJobView

NotebookIdleShutdownConfig

NotebookRuntimeType

NotebookSoftwareConfig

PSCAutomationConfig

PersistentDiskSpec

PipelineState

PredictResponse

PredictSchemata

PrivateServiceConnectConfig

PurgeArtifactsMetadata

PurgeArtifactsResponse

PurgeContextsMetadata

PurgeContextsResponse

PurgeExecutionsMetadata

PurgeExecutionsResponse

QueryReasoningEngineResponse

RagChunk

RagContexts

RagEngineConfig

RagFileTransformationConfig

RagQuery

ReadFeatureValuesResponse

RebootPersistentResourceOperationMetadata

RecordErrorType

RestoreDatasetVersionOperationMetadata

SafetySetting

Schema

SessionEvent

ShieldedVmConfig

StartNotebookRuntimeOperationMetadata

StreamingPredictResponse

SuggestTrialsMetadata

SuggestTrialsResponse

Tensor

TensorboardBlob

TimeSeriesData

TimeSeriesDataPoint

UndeployIndexOperationMetadata

UndeployIndexResponse

UndeployModelOperationMetadata

UndeployModelResponse

UpdateDeploymentResourcePoolOperationMetadata

UpdateExplanationDatasetOperationMetadata

UpdateExplanationDatasetResponse

UpdateFeatureGroupOperationMetadata

UpdateFeatureOnlineStoreOperationMetadata

UpdateFeatureOperationMetadata

UpdateFeatureViewOperationMetadata

UpdateFeaturestoreOperationMetadata

UpdateIndexOperationMetadata

UpdateModelDeploymentMonitoringJobOperationMetadata

UpdatePersistentResourceOperationMetadata

UpdateSpecialistPoolOperationMetadata

UpdateTensorboardOperationMetadata

UpgradeNotebookRuntimeOperationMetadata

UploadModelOperationMetadata

UploadModelResponse

v1beta1

REST Resources

media

Overview

upload

operations

Overview

cancel

delete

get

list

wait

projects

Overview

fetchPublisherModelConfig

setPublisherModelConfig

projects.locations

Overview

askContexts

asyncRetrieveContexts

augmentPrompt

corroborateContent

deploy

deployPublisherModel

evaluateDataset

evaluateInstances

generateInstanceRubrics

generateLossClusters

generateSyntheticData

getRagEngineConfig

recommendSpec

retrieveContexts

updateRagEngineConfig

projects.locations.agents

Overview

create

delete

get

list

patch

projects.locations.batchPredictionJobs

Overview

cancel

create

delete

get

list

projects.locations.cachedContents

Overview

create

delete

get

list

patch

projects.locations.customJobs

Overview

cancel

create

delete

get

list

projects.locations.datasets

Overview

assemble

assess

create

delete

export

get

import

list

patch

searchDataItems

projects.locations.datasets.annotationSpecs

Overview

get

projects.locations.datasets.dataItems

Overview

list

projects.locations.datasets.dataItems.annotations

Overview

list

projects.locations.datasets.datasetVersions

Overview

create

delete

get

list

patch

restore

projects.locations.datasets.savedQueries

Overview

delete

list

projects.locations.deploymentResourcePools

Overview

create

delete

get

list

patch

queryDeployedModels

projects.locations.endpoints

Overview

computeTokens

countTokens

create

delete

deployModel

directPredict

directRawPredict

explain

generateContent

get

getIamPolicy

list

mutateDeployedModel

patch

predict

predictLongRunning

rawPredict

serverStreamingPredict

setIamPolicy

streamGenerateContent

streamRawPredict

testIamPermissions

undeployModel

update

projects.locations.endpoints.chat

Overview

completions

projects.locations.endpoints.responses

Overview

delete

get

projects.locations.exampleStores

Overview

create

delete

fetchExamples

get

list

patch

removeExamples

searchExamples

upsertExamples

projects.locations.extensions

Overview

delete

execute

get

import

list

patch

query

projects.locations.featureGroups

Overview

create

delete

get

getIamPolicy

list

patch

setIamPolicy

testIamPermissions

projects.locations.featureGroups.featureMonitors

Overview

create

delete

get

list

patch

projects.locations.featureGroups.featureMonitors.featureMonitorJobs

Overview

create

get

list

projects.locations.featureGroups.features

Overview

batchCreate

create

delete

get

list

patch

projects.locations.featureOnlineStores

Overview

create

delete

get

getIamPolicy

list

patch

setIamPolicy

testIamPermissions

projects.locations.featureOnlineStores.featureViews

Overview

create

delete

directWrite

fetchFeatureValues

generateFetchAccessToken

get

getIamPolicy

list

patch

searchNearestEntities

setIamPolicy

streamingFetchFeatureValues

sync

testIamPermissions

projects.locations.featureOnlineStores.featureViews.featureViewSyncs

Overview

get

list

projects.locations.featurestores

Overview

batchReadFeatureValues

create

delete

get

getIamPolicy

list

patch

searchFeatures

setIamPolicy

testIamPermissions

projects.locations.featurestores.entityTypes

Overview

create

delete

deleteFeatureValues

exportFeatureValues

get

getIamPolicy

importFeatureValues

list

patch

readFeatureValues

setIamPolicy

streamingReadFeatureValues

testIamPermissions

writeFeatureValues

projects.locations.featurestores.entityTypes.features

Overview

batchCreate

create

delete

get

list

patch

projects.locations.hyperparameterTuningJobs

Overview

cancel

create

delete

get

list

projects.locations.indexEndpoints

Overview

create

delete

deployIndex

get

list

mutateDeployedIndex

patch

undeployIndex

projects.locations.indexes

Overview

create

delete

get

import

list

patch

removeDatapoints

upsertDatapoints

projects.locations.metadataStores

Overview

create

delete

get

list

projects.locations.metadataStores.artifacts

Overview

create

delete

get

list

patch

purge

queryArtifactLineageSubgraph

projects.locations.metadataStores.contexts

Overview

addContextArtifactsAndExecutions

addContextChildren

create

delete

get

list

patch

purge

queryContextLineageSubgraph

removeContextChildren

projects.locations.metadataStores.executions

Overview

addExecutionEvents

create

delete

get

list

patch

purge

queryExecutionInputsAndOutputs

projects.locations.metadataStores.metadataSchemas

Overview

create

get

list

projects.locations.migratableResources

Overview

batchMigrate

search

projects.locations.modelDeploymentMonitoringJobs

Overview

create

delete

get

list

patch

pause

resume

searchModelDeploymentMonitoringStatsAnomalies

projects.locations.modelMonitors

Overview

create

delete

get

list

patch

searchModelMonitoringAlerts

searchModelMonitoringStats

projects.locations.modelMonitors.modelMonitoringJobs

Overview

create

delete

get

list

projects.locations.models

Overview

copy

delete

deleteVersion

export

get

getIamPolicy

list

listCheckpoints

listVersions

mergeVersionAliases

patch

setIamPolicy

testIamPermissions

updateExplanationDataset

upload

projects.locations.models.evaluations

Overview

get

import

list

projects.locations.models.evaluations.slices

Overview

batchImport

get

list

projects.locations.notebookExecutionJobs

Overview

create

delete

get

list

projects.locations.notebookRuntimeTemplates

Overview

create

delete

get

getIamPolicy

list

patch

setIamPolicy

testIamPermissions

projects.locations.notebookRuntimes

Overview

assign

delete

get

list

start

stop

upgrade

projects.locations.onlineEvaluators

Overview

activate

create

delete

get

list

patch

suspend

projects.locations.operations

Overview

cancel

delete

get

list

wait

projects.locations.persistentResources

Overview

create

delete

get

list

patch

reboot

projects.locations.pipelineJobs

Overview

batchCancel

batchDelete

cancel

create

delete

get

list

projects.locations.publishers.models

Overview

computeTokens

countTokens

embedContent

export

fetchPublisherModelConfig

generateContent

getIamPolicy

predict

predictLongRunning

rawPredict

serverStreamingPredict

setPublisherModelConfig

streamGenerateContent

streamRawPredict

projects.locations.ragCorpora

Overview

create

delete

get

list

patch

projects.locations.ragCorpora.ragDataSchemas

Overview

batchCreate

batchDelete

create

delete

get

list

projects.locations.ragCorpora.ragFiles

Overview

delete

get

import

list

projects.locations.ragCorpora.ragFiles.ragMetadata

Overview

batchCreate

batchDelete

create

delete

get

list

patch

projects.locations.reasoningEngines

Overview

asyncQuery

cancelAsyncQuery

create

delete

get

list

patch

query

streamQuery

projects.locations.reasoningEngines.memories

Overview

create

delete

generate

get

ingestEvents

list

patch

retrieve

retrieveProfiles

projects.locations.reasoningEngines.runtimeRevisions

Overview

delete

get

list

query

streamQuery

projects.locations.reasoningEngines.sessions

Overview

appendEvent

create

delete

get

list

patch

projects.locations.reasoningEngines.sessions.events

Overview

list

projects.locations.schedules

Overview

create

delete

get

list

patch

pause

resume

projects.locations.skills

Overview

create

delete

get

list

patch

retrieve

projects.locations.skills.revisions

Overview

get

list

projects.locations.specialistPools

Overview

create

delete

get

list

patch

projects.locations.studies

Overview

create

delete

get

list

lookup

projects.locations.studies.trials

Overview

addTrialMeasurement

checkTrialEarlyStoppingState

complete

create

delete

get

list

listOptimalTrials

stop

suggest

projects.locations.tensorboards

Overview

batchRead

create

delete

get

list

patch

readSize

readUsage

projects.locations.tensorboards.experiments

Overview

batchCreate

create

delete

get

list

patch

write

projects.locations.tensorboards.experiments.runs

Overview

batchCreate

create

delete

get

list

patch

write

projects.locations.tensorboards.experiments.runs.timeSeries

Overview

create

delete

exportTensorboardTimeSeries

get

list

patch

read

readBlobData

projects.locations.trainingPipelines

Overview

cancel

create

delete

get

list

projects.locations.tuningJobs

Overview

cancel

create

get

list

rebaseTunedModel

projects.modelGardenEula

Overview

accept

check

projects.publishers.models

Overview

enableModel

publishers.models

Overview

get

list

Types

ActivateOnlineEvaluatorOperationMetadata

AggregationMetric

Annotation

ApiKeyConfig

AssignNotebookRuntimeOperationMetadata

AutomaticResources

AutoraterConfig

BatchCancelPipelineJobsResponse

BatchCreateFeaturesOperationMetadata

BatchCreateFeaturesResponse

BatchDedicatedResources

BatchDeletePipelineJobsResponse

BatchMigrateResourcesOperationMetadata

BatchMigrateResourcesResponse

BatchReadFeatureValuesOperationMetadata

BatchReadFeatureValuesResponse

BigQueryDestination

BigQuerySource

CheckTrialEarlyStoppingStateMetatdata

CheckTrialEarlyStoppingStateResponse

ComputeTokensResponse

CopyModelOperationMetadata

CopyModelResponse

CountTokensResponse

CreateDatasetOperationMetadata

CreateDatasetVersionOperationMetadata

CreateDeploymentResourcePoolOperationMetadata

CreateEndpointOperationMetadata

CreateEntityTypeOperationMetadata

CreateExtensionControllerOperationMetadata

CreateFeatureGroupOperationMetadata

CreateFeatureOnlineStoreOperationMetadata

CreateFeatureOperationMetadata

CreateFeatureViewOperationMetadata

CreateFeaturestoreOperationMetadata

CreateIndexEndpointOperationMetadata

CreateIndexOperationMetadata

CreateMetadataStoreOperationMetadata

CreateModelMonitorOperationMetadata

CreateNotebookExecutionJobOperationMetadata

CreateNotebookRuntimeTemplateOperationMetadata

CreateOnlineEvaluatorOperationMetadata

CreatePersistentResourceOperationMetadata

CreateRegistryFeatureOperationMetadata

CreateSolverOperationMetadata

CreateSpecialistPoolOperationMetadata

CreateTensorboardOperationMetadata

CsvSource

DataItem

DedicatedResources

DeleteFeatureValuesOperationMetadata

DeleteFeatureValuesResponse

DeleteMetadataStoreOperationMetadata

DeleteOnlineEvaluatorOperationMetadata

DeleteOperationMetadata

DeleteReasoningEngineRuntimeRevisionOperationMetadata

DeployIndexOperationMetadata

DeployIndexResponse

DeployModelOperationMetadata

DeployModelResponse

DeploySolverOperationMetadata

DeploymentStage

DeprecatedAgentConfig

DestinationFeatureSetting

EncryptionSpec

Event

Example

ExamplesArrayFilter

Explanation

ExplanationSpec

ExportDataOperationMetadata

ExportDataResponse

ExportFeatureValuesOperationMetadata

ExportFeatureValuesResponse

ExportModelOperationMetadata

ExportModelResponse

ExportPublisherModelOperationMetadata

ExportPublisherModelResponse

Fact

FailedRubric

FeatureSelectionConfig

FeatureSelector

FeatureStatsAndAnomaly

FeatureStatsAndAnomalySpec

FeatureStatsAnomaly

FeatureValue

FeatureValueDestination

FeatureViewDataFormat

FeatureViewDataKey

FeaturestoreMonitoringConfig

FetchFeatureValuesResponse

FlexStart

GcsSource

GenerateContentResponse

GenerateLossClustersOperationMetadata

GenerateLossClustersResponse

GenerateVideoResponse

GenericOperationMetadata

GroundingMetadata

ImportDataOperationMetadata

ImportDataResponse

ImportExtensionOperationMetadata

ImportFeatureValuesOperationMetadata

ImportFeatureValuesResponse

InstanceData

JobState

LineageSubgraph

ListFeaturesResponse

MemoryType

Metric

ModalityTokenCount

ModelContainerSpec

ModelExplanation

ModelMonitoringAlertConfig

ModelMonitoringInput

ModelMonitoringNotificationSpec

ModelMonitoringObjectiveConfig

ModelMonitoringOutputSpec

MutateDeployedIndexOperationMetadata

MutateDeployedIndexResponse

MutateDeployedModelOperationMetadata

MutateDeployedModelResponse

NearestNeighborSearchOperationMetadata

NetworkSpec

NotebookEucConfig

NotebookExecutionJobView

NotebookIdleShutdownConfig

NotebookRuntimeType

NotebookSoftwareConfig

PSCAutomationConfig

PersistentDiskSpec

PipelineState

PredictLongRunningMetadata

PredictLongRunningResponse

PredictResponse

PredictSchemata

PrivateServiceConnectConfig

PublisherModelConfig

PublisherModelEulaAcceptance

PublisherModelView

PurgeArtifactsMetadata

PurgeArtifactsResponse

PurgeContextsMetadata

PurgeContextsResponse

PurgeExecutionsMetadata

PurgeExecutionsResponse

QueryReasoningEngineResponse

RagChunk

RagContexts

RagEngineConfig

RagFileChunkingConfig

RagFileMetadataConfig

RagFileParsingConfig

RagFileTransformationConfig

RagQuery

ReadFeatureValuesResponse

ReasoningEngineSpec

RebootPersistentResourceOperationMetadata

RecordErrorType

RestoreDatasetVersionOperationMetadata

Rubric

SamplingStrategy

SearchKeyGenerationMethod

SessionEvent

ShieldedVmConfig

SliceSpec

StartNotebookRuntimeOperationMetadata

StoredContentsExampleFilter

StreamingPredictResponse

SuggestTrialsMetadata

SuggestTrialsResponse

SuspendOnlineEvaluatorOperationMetadata

TabularObjective

Tensor

TensorboardBlob

ThresholdConfig

TimeSeriesData

TimeSeriesDataPoint

UndeployIndexOperationMetadata

UndeployIndexResponse

UndeployModelOperationMetadata

UndeployModelResponse

UndeploySolverOperationMetadata

UpdateDeploymentResourcePoolOperationMetadata

UpdateExplanationDatasetOperationMetadata

UpdateExplanationDatasetResponse

UpdateFeatureGroupOperationMetadata

UpdateFeatureOnlineStoreOperationMetadata

UpdateFeatureOperationMetadata

UpdateFeatureViewOperationMetadata

UpdateFeaturestoreOperationMetadata

UpdateIndexOperationMetadata

UpdateModelDeploymentMonitoringJobOperationMetadata

UpdateModelMonitorOperationMetadata

UpdateOnlineEvaluatorOperationMetadata

UpdatePersistentResourceOperationMetadata

UpdateSpecialistPoolOperationMetadata

UpdateTensorboardOperationMetadata

UpgradeNotebookRuntimeOperationMetadata

UploadModelOperationMetadata

UploadModelResponse

Shared types

Types

AcceleratorType

Algorithm

AnnotationSpecColor

AutoMlForecasting

AutoMlImageClassification

AutoMlImageObjectDetection

AutoMlImageSegmentation

AutoMlTables

Binding

Blob

BoundingBoxMetrics

CancelOperationRequest

ClassificationEvaluationMetrics

ClassificationPredictionResult

Code

CodeExecutionResult

Color

ConfusionMatrix

ContainerSpec

Content

CustomJobMetadata

CustomJobSpec

CustomTask

Date

DeleteOperationRequest

DynamicRetrievalConfig

EnterpriseWebSearch

EnvVar

Environment

ExportEvaluatedDataItemsConfig

FeatureSelectionPreference

ForecastingEvaluationMetrics

FunctionCallingConfig

FunctionDeclaration

GeminiExample

GeminiRequestReadConfig

GeneralTextGenerationEvaluationMetrics

GenerateVideoResponse

GetIamPolicyRequest

GetOperationRequest

GoalType

HarmBlockMethod

HarmBlockThreshold

HarmCategory

HierarchyConfig

HttpBody

HyperparameterTuningJobMetadata

HyperparameterTuningJobSpec

HyperparameterTuningTask

ImageBoundingBoxAnnotation

ImageClassificationAnnotation

ImageClassificationPredictionInstance

ImageClassificationPredictionParams

ImageDataItem

ImageDatasetMetadata

ImageObjectDetectionEvaluationMetrics

ImageObjectDetectionPredictionInstance

ImageObjectDetectionPredictionParams

ImageObjectDetectionPredictionResult

ImageSegmentationAnnotation

ImageSegmentationEvaluationMetrics

ImageSegmentationPredictionInstance

ImageSegmentationPredictionParams

ImageSegmentationPredictionResult

Interval

Language

Level

ListOperationsRequest

ListOperationsResponse

MeasurementSelectionType

MediaResolution

Modality

Mode

ModelRoutingPreference

ModelType

MultimodalDatasetMetadata

ObservationNoise

Outcome

PairwiseTextGenerationEvaluationMetrics

PersonGeneration

PhishBlockThreshold

Policy

PredictionResult

QuestionAnsweringEvaluationMetrics

RegressionEvaluationMetrics

ScaleType

Schema

Seq2SeqPlusForecasting

SetIamPolicyRequest

Strategy

StudySpec

SuccessfulStopReason

SummarizationEvaluationMetrics

TablesDatasetMetadata

TabularClassificationPredictionResult

TabularRegressionPredictionResult

TaskType

TestIamPermissionsRequest

TestIamPermissionsResponse

TextClassificationAnnotation

TextClassificationPredictionInstance

TextDataItem

TextDatasetMetadata

TextEmbedding

TextEmbeddingPredictionInstance

TextEmbeddingPredictionParams

TextEmbeddingPredictionResult

TextExtractionAnnotation

TextExtractionEvaluationMetrics

TextExtractionPredictionInstance

TextExtractionPredictionResult

TextSentimentAnnotation

TextSentimentEvaluationMetrics

TextSentimentPredictionInstance

TextSentimentPredictionResult

TextSentimentSavedQueryMetadata

TftFeatureImportance

TftForecasting

ThinkingLevel

TimeSegment

TimeSeriesDatasetMetadata

TimeSeriesForecastingPredictionResult

TrackMetrics

Type

VideoActionMetrics

VideoActionRecognitionAnnotation

VideoActionRecognitionMetrics

VideoActionRecognitionPredictionInstance

VideoActionRecognitionPredictionParams

VideoActionRecognitionPredictionResult

VideoClassificationAnnotation

VideoClassificationPredictionInstance

VideoClassificationPredictionParams

VideoClassificationPredictionResult

VideoDataItem

VideoDatasetMetadata

VideoGenerationModelInstance

VideoGenerationModelParams

VideoGenerationModelResult

VideoObjectTrackingAnnotation

VideoObjectTrackingMetrics

VideoObjectTrackingPredictionInstance

VideoObjectTrackingPredictionParams

VideoObjectTrackingPredictionResult

VisionEmbeddingModelInstance

VisionEmbeddingModelParams

VisionEmbeddingModelResult

VisualInspectionClassificationLabelSavedQueryMetadata

VisualInspectionMaskSavedQueryMetadata

WaitOperationRequest

WindowConfig

RPC API reference

Overview

cloud.ai.large_models.vision

google.api

google.cloud.aiplatform.v1

Overview

schema

Overview

modelevaluation.metrics

predict.instance

predict.params

predict.prediction

trainingjob.definition

google.cloud.aiplatform.v1beta1

Overview

schema

Overview

modelevaluation.metrics

predict.instance

predict.params

predict.prediction

trainingjob.definition

google.iam.v1

google.longrunning

google.rpc

google.type

Model API guides

Gemini API

Generate content

Function calling

Prompt classes

Grounding

Code execution API

Live API

API errors

Embeddings API

Text embeddings

Multimodal embeddings

Lyria music generation API

Batch prediction API

Tuning API

Gen AI evaluation API

RAG API

RAG API v1

RAG API v1beta1

Retrieval and generation output of RAG

CountTokens API

Interactions API

Long-running operations

MCP reference

Use the MCP server

Overview

Tools

create_endpoint

get_endpoint

list_endpoints

update_endpoint

delete_endpoint

create_prompt

get_prompt

list_prompts

update_prompt

delete_prompt

upload_model

list_models

get_model

update_model

delete_model

get_operation

evaluate_instances

list_tuning_jobs

get_tuning_job

cancel_tuning_job

predict

raw_predict

generate_content

count_tokens

embed_content

colab_enterprise_create_notebook_runtime_template

colab_enterprise_get_notebook_runtime_template

colab_enterprise_list_notebook_runtime_templates

colab_enterprise_delete_notebook_runtime_template

colab_enterprise_update_notebook_runtime_template

colab_enterprise_create_notebook_runtime

colab_enterprise_get_notebook_runtime

colab_enterprise_list_notebook_runtimes

colab_enterprise_delete_notebook_runtime

colab_enterprise_upgrade_notebook_runtime

colab_enterprise_start_notebook_runtime

colab_enterprise_stop_notebook_runtime

notebook_execution_create_job

notebook_execution_get_job

notebook_execution_list_jobs

notebook_execution_delete_job

create_notebook_execution_schedule

delete_notebook_execution_schedule

get_notebook_execution_schedule

list_notebook_execution_schedules

pause_notebook_execution_schedule

resume_notebook_execution_schedule

update_notebook_execution_schedule

Notebooks reference

Overview

Authenticate to Agent Platform Workbench

gcloud CLI reference

gcloud workbench

gcloud notebooks

gcloud beta notebooks

Client libraries

Overview

C++ reference

C# reference

Go reference

Java reference

Node.js reference

PHP reference

Python reference

Ruby reference

REST reference

Overview

v2

REST Resources

projects.locations

Overview

get

list

projects.locations.instances

Overview

checkUpgradability

create

delete

diagnose

get

getConfig

getIamPolicy

list

patch

reset

resizeDisk

restore

rollback

setIamPolicy

start

stop

testIamPermissions

upgrade

projects.locations.operations

Overview

cancel

delete

get

list

v1

REST Resources

projects.locations

Overview

get

list

projects.locations.environments

Overview

create

delete

get

list

projects.locations.executions

Overview

create

delete

get

list

projects.locations.instances

Overview

create

delete

diagnose

get

getIamPolicy

getInstanceHealth

isUpgradeable

list

migrate

register

report

reset

rollback

setAccelerator

setIamPolicy

setLabels

setMachineType

start

stop

testIamPermissions

updateConfig

updateMetadataItems

updateShieldedInstanceConfig

upgrade

projects.locations.operations

Overview

cancel

delete

get

list

projects.locations.runtimes

Overview

create

delete

get

getIamPolicy

list

migrate

patch

reportEvent

reset

setIamPolicy

start

stop

switch

testIamPermissions

projects.locations.schedules

Overview

create

delete

get

list

Types

ContainerImage

ExecutionTemplate

UpgradeType

VmImage

Shared types

Types

Binding

CancelOperationRequest

DeleteOperationRequest

GetIamPolicyRequest

GetLocationRequest

GetOperationRequest

ListLocationsRequest

ListLocationsResponse

ListOperationsRequest

ListOperationsResponse

Policy

SetIamPolicyRequest

TestIamPermissionsRequest

TestIamPermissionsResponse

RPC reference

Overview

google.cloud.common

google.cloud.location

google.cloud.notebooks.v1

google.cloud.notebooks.v2

google.iam.v1

google.longrunning

google.rpc

google.type

Vector Search REST API reference

Overview

v1

REST Resources

projects.locations

Overview

get

list

projects.locations.collections

Overview

create

delete

exportDataObjects

get

importDataObjects

list

patch

projects.locations.collections.dataObjects

Overview

aggregate

batchCreate

batchDelete

batchSearch

batchUpdate

create

delete

get

patch

query

search

projects.locations.collections.indexes

Overview

create

delete

get

list

patch

projects.locations.operations

Overview

cancel

delete

get

list

Types

OutputFields

SearchDataObjectsResponse

SearchHint

SemanticSearch

TextSearch

VectorSearch

v1beta

REST Resources

projects.locations

Overview

get

list

projects.locations.collections

Overview

create

delete

exportDataObjects

get

importDataObjects

list

patch

projects.locations.collections.dataObjects

Overview

aggregate

batchCreate

batchDelete

batchSearch

batchUpdate

create

delete

get

patch

query

search

projects.locations.collections.indexes

Overview

create

delete

get

list

patch

projects.locations.operations

Overview

cancel

delete

get

list

Types

OutputFields

SearchDataObjectsResponse

SearchHint

SemanticSearch

TextSearch

VectorSearch

Shared types

Types

CancelOperationRequest

DeleteOperationRequest

GetLocationRequest

GetOperationRequest

ListLocationsRequest

ListLocationsResponse

ListOperationsRequest

ListOperationsResponse

Resources

All resources

Glossary

Billing questions

Agent-related support and resources

Quotas and system limits

Supported locations

Get help for agents

Model-related support and resources

Data residency

Deployment and endpoint locations

Supported capabilities

Throughput quota

Frequently asked questions

Machine learning services

Locations

Quotas

Troubleshooting

Support policy

Shared responsibility

Framework support policy

Supported frameworks

Security bulletins

Service level agreement

Security controls

AI Agent Ecosystem Program

Overview

Partners

Agent Platform and zero data retention

Release notes

Name changes from Vertex AI

Pricing

Agent Platform

Generative AI

AI and ML

Application development

Application hosting

Compute

Data analytics and pipelines

Databases

Distributed, hybrid, and multicloud

Industry solutions

Migration

Networking

Observability and monitoring

Security

Storage

Access and resources management

Costs and usage management

Infrastructure as code

SDK, languages, frameworks, and tools

Agent Platform

Generative AI

Home

Documentation

AI and ML

Gemini Enterprise Agent Platform

Send feedback

# Gemini Enterprise Agent Platform and zero data retention Stay organized with collections Save and categorize content based on your preferences.

Google was the first in the industry to publish an AI/ML Privacy Commitment , which outlines our belief that customers should have the highest level of security and control over their data that is stored in the cloud. That commitment extends to Google Cloud's generative AI products. Google ensures that its teams are following these commitments through robust data governance practices, which include reviews of the data that Google Cloud uses in the development of its products. More details about how Google processes data can also be found in Google's Cloud Data Processing Addendum (CDPA).

## Training restriction

As outlined in Section 17 "Training Restriction" in the Service Terms section of Service Specific Terms , Google won't use your data to train or fine-tune any AI/ML models without your prior permission or instruction. This applies to all managed models on Gemini Enterprise Agent Platform, including GA and pre-GA models.

## Customer data retention and achieving zero data retention

Customer data is retained in Gemini Enterprise Agent Platform for Models as a Service (MaaS) for limited periods of time in the following scenarios and conditions. To achieve zero data retention, customers must take specific actions within each of these areas:

Prompt logging for abuse monitoring for Google models : As outlined in Section 4.3 "Generative AI Safety and Abuse" of Google Cloud Platform Terms of Service , Google may log prompts to detect potential abuse and violations of its Acceptable Use Policy and Prohibited Use Policy as part of providing generative AI services to customers. Only customers whose use of Google Cloud is governed by the Google Cloud Platform Terms of Service are subject to prompt logging for abuse monitoring. If you are in scope for prompt logging for abuse monitoring and want zero data retention, you can request an exception for abuse monitoring. See Abuse monitoring .

Prompt and response logging for abuse monitoring for Advanced AI models : Certain models or features may also be subject to additional prompt and response logging to prevent abuse, as described in the Advanced AI Safety Addendum . Zero data retention may not be possible when using some Advanced AI features. Please contact your account team for clarification. See Abuse monitoring for more information.

Grounding with Google Search : As outlined in Section 19 "Generative AI Services: Grounding with Google Search" of the Service Specific Terms , Google stores prompts and contextual information that customers may provide, and generated output for thirty (30) days for the purposes of creating grounded results and search suggestions, and this stored information may be used for debugging and testing of systems that support grounding with Google Search. There is no way to disable the storage of this information if you use Grounding with Google Search. If you require zero data retention, we recommend using Web Grounding for Enterprise .

Grounding with Google Maps : As outlined in Section 19 "Generative AI Services: Grounding with Google Maps" of the Service Specific Terms , Google stores prompts and contextual information that customers may provide, and generated output for thirty (30) days for the purposes of creating grounded results, and this stored information may only be used for reliability engineering, such as debugging in case of service issues, of systems that support grounding with Google Maps. There is no way to disable the storage of this information if you use Grounding with Google Maps.

Request-response logging : This feature is disabled by default. It can be enabled using a configuration setting on a per-model, per-project basis. Enabling this logging causes certain requests and responses to the specified model to be written to a designated BigQuery table. To achieve zero data retention, do not enable this feature. For more information about this feature, including how to enable or disable it, or read the current configuration setting, see Log requests and responses .

This applies to all managed models on Gemini Enterprise Agent Platform, including GA and pre-GA models.

## Google models

To achieve zero data retention for Google trained models, customers must take additional specific actions within each of these areas:

### Session resumption for Gemini Live API

Session resumption for Gemini Live API is disabled by default. It must be enabled by the user every time they call the API by specifying the field in the API request, and project-level privacy is enforced for cached data. Enabling Session Resumption allows the user to reconnect to a previous session within 24 hours by storing cached data, including text, video, and audio prompt data and model outputs, for up to 24 hours. To achieve zero data retention, do not enable this feature. For more information about this feature, including how to enable it, see Gemini Live API .

### In-memory data caching

By default, Google's published Gemini models cache Customer Data (inputs, outputs, and derived data) in-memory to reduce latency and accelerate responses. This data is stored only in-memory (not at-rest), is isolated at the project level, and has a 24-hour TTL. Cached data is used only for improving service performance and adheres to all Data Residency requirements for the selected location and does not violate zero data retention. This feature can be disabled at the project level.

#### Enabling and disabling data caching

You can use the following curl commands to get caching status, disable caching, or re-enable caching. When you disable or re-enable caching, the change applies to all Google Cloud regions. For more information about using Identity and Access Management to grant permissions required to enable or disable caching, see Gemini Enterprise Agent Platform access control with IAM . Expand the following sections to learn how to get the current cache setting, to disable caching, and to enable caching.

#### Get current caching setting

Run the following command to determine if caching is enabled or turned off for a project. To run this command, a user must be granted one of the following roles: roles/aiplatform.viewer , roles/aiplatform.user , or roles/aiplatform.admin .

PROJECT_ID = PROJECT_ID # Setup project_id $ gcloud config set project PROJECT_ID # GetCacheConfig $ curl -X GET \ -H "Authorization: Bearer $( gcloud auth application-default print-access-token ) " \ -H "Content-Type: application/json" \ https://us-central1-aiplatform.googleapis.com/v1/projects/ PROJECT_ID /cacheConfig # Response if caching is enabled (caching is enabled by default). { "name" : "projects/ PROJECT_ID /cacheConfig" } # Response if caching is turned off. { "name" : "projects/ PROJECT_ID /cacheConfig" "disableCache" : true }

#### Turn off caching

Run the following curl command to disable caching for a Google Cloud project. To run this command, a user must be granted the Gemini Enterprise Agent Platform administrator role, roles/aiplatform.admin .

PROJECT_ID = PROJECT_ID # Setup project_id $ gcloud config set project PROJECT_ID # Setup project_id. $ gcloud config set project ${ PROJECT_ID } # Opt-out of caching. $ curl -X PATCH \ -H "Authorization: Bearer $( gcloud auth application-default print-access-token ) " \ -H "Content-Type: application/json" \ https://us-central1-aiplatform.googleapis.com/v1/projects/ PROJECT_ID /cacheConfig \ -d '{ "name": "projects/ PROJECT_ID /cacheConfig", "disableCache": true }' # Response. { "name" : "projects/ PROJECT_ID /locations/us-central1/projects/ PROJECT_ID /cacheConfig/operations/ ${ OPERATION_ID } " , "done" : true, "response" : { "@type" : "type.googleapis.com/google.protobuf.Empty" } }

#### Enable caching

If you disabled caching for a Google Cloud project and want re-enable it, run the following curl command. To run this command, a user must be granted the Gemini Enterprise Agent Platform administrator role, roles/aiplatform.admin .

PROJECT_ID = PROJECT_ID LOCATION_ID = "us-central1" # Setup project_id $ gcloud config set project PROJECT_ID # Setup project_id. $ gcloud config set project ${ PROJECT_ID } # Opt in to caching. $ curl -X PATCH -H "Authorization: Bearer $( gcloud auth application-default print-access-token ) " -H "Content-Type: application/json" https://us-central1-aiplatform.googleapis.com/v1/projects/ PROJECT_ID /cacheConfig -d '{ "name": "projects/ PROJECT_ID /cacheConfig", "disableCache": false }' # Response. { "name" : "projects/ PROJECT_ID /locations/us-central1/projects/ PROJECT_ID /cacheConfig/operations/ ${ OPERATION_NUMBER } " , "done" : true, "response" : { "@type" : "type.googleapis.com/google.protobuf.Empty" } }

## What's next

Overview

### Responsible AI

Learn about some of the limitations to generative AI and recommended practices for using generative AI.

Overview

### How Gemini for Google Cloud uses your data

Learn how Gemini for Google Cloud conforms to Google's privacy commitment with generative AI technologies.

Send feedback

Except as otherwise noted, the content of this page is licensed under the Creative Commons Attribution 4.0 License , and code samples are licensed under the Apache 2.0 License . For details, see the Google Developers Site Policies . Java is a registered trademark of Oracle and/or its affiliates.

Last updated 2026-06-12 UTC.

Need to tell us more? [[["Easy to understand","easyToUnderstand","thumb-up"],["Solved my problem","solvedMyProblem","thumb-up"],["Other","otherUp","thumb-up"]],[["Hard to understand","hardToUnderstand","thumb-down"],["Incorrect information or sample code","incorrectInformationOrSampleCode","thumb-down"],["Missing the information/samples I need","missingTheInformationSamplesINeed","thumb-down"],["Other","otherDown","thumb-down"]],["Last updated 2026-06-12 UTC."],[],[]]

### Products and pricing

See all products

Google Cloud pricing

Google Cloud Marketplace

Contact sales

### Support

Community forums

Support

Release Notes

System status

### Resources

GitHub

Getting Started with Google Cloud

Code samples

Cloud Architecture Center

Training and Certification

### Engage

Blog

Events

X (Twitter)

Google Cloud on YouTube

Google Cloud Tech on YouTube

About Google

Privacy

Site terms

Google Cloud terms

Manage cookies

Our third decade of climate action: join us

Sign up for the Google Cloud newsletter Subscribe

English

Deutsch

Español – América Latina

Français

Indonesia

Italiano

Português – Brasil

中文 – 简体

中文 – 繁體

日本語

한국어
